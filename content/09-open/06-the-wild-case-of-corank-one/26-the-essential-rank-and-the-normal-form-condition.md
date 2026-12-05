---
title: The essential rank and the normal form condition
nodes: []
sources: [Gir83, Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The essential rank and the normal form condition

This section studies two questions on the rational complete fields of Section 6.11. The first question asks how many coordinates of a field are spectator coordinates in the sense of Section 6.16. We define the essential rank $\operatorname{er}(\mathbb{F})$ of a field $\mathbb{F}$ (Definition 6.26.5). For $1 \le r \le m - 1$ we show that $\operatorname{er}(\mathbb{F}) \le r$ if and only if $\mathbb{F}$ is isomorphic to a field $\mathbb{F}_0\langle y\rangle$ of Definition 6.16.2 over a base of rational rank $r$ (Proposition 6.26.7). So the results of Sections 6.16, 6.21, 6.24 and 6.25 on the fields $\mathbb{F}_0\langle z\rangle$ are results on the fields with $\operatorname{er}(\mathbb{F}) \le m - 1$, and the fields with $\operatorname{er}(\mathbb{F}) = m$ are outside them. We compute the essential rank of the known fields, and we give a tie over a base of rational rank $2$ (Example 6.26.11).

The second question is a normal form condition (NF): each field between $\mathbb{F}^p$ and $\mathbb{F}$ of degree $p$ over $\mathbb{F}^p$ contains a member of a rational coordinate system. The condition (NF) is the sufficient condition after Problem 6.11.13 in another form (Proposition 6.26.16), it gives (UP) (Proposition 6.26.17), and for $m = 1$ it follows from the readings (G1) to (G4) of Section 6.13 (Proposition 6.26.21). We also study a direction property (DIR), and we show that the proof of Theorem 6.24.12, part 1, works over a base of each rational rank with (DIR) (Proposition 6.26.23).

The section does not do more than this. It gives no case of (UP) for a general field of rational rank $m \ge 3$. Theorem 7.14.1 solves Problem 6.11.13 by another route. It does not decide whether (UP) gives (NF) for any $m \ge 2$. It proves no case of local uniformization or of resolution of singularities, and resolution of singularities in characteristic $p$ in dimension $4$ and higher is not solved.

### The setting and the notation

We use the conventions of Sections 6.11, 6.12, 6.16 and 6.22. So $k$ is algebraically closed of characteristic $p > 0$. If we do not say otherwise, $\mathbb{F}$ is a rational complete field of rational rank $m$ of the analytic regime (Definition 6.11.7), with the valuation $\nu$, the value group $\Gamma \subseteq \mathbb{R}$ and the residue field $k$. We say *system* for a rational coordinate system, and *member* of a system for one of its $m + 1$ elements. By Lemma 6.11.9, part 1, a system is a $p$-basis of $\mathbb{F}$, so no member of a system lies in $\mathbb{F}^p$. The set $\mathcal{S} = \mathcal{S}(\mathbb{F})$ is the set of Section 6.11: the elements $s \in \mathbb{F} \setminus \mathbb{F}^p$ for which $\mathbb{F}(s^{1/p})$ is a rational complete field of rational rank $m$. We say that (UP) holds for $\mathbb{F}$ if $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$.

For a subfield $L \subseteq \mathbb{F}$ we write $\Gamma_L$ for the value group of $\nu$ on $L$. We put $s_{\mathbb{F}} = \dim_{\mathbb{F}_p}\Gamma/p\Gamma$. The field $\mathbb{F}$ is in the open class if $s_{\mathbb{F}} < m$ (Section 6.12). For a system $(T, X) = (T, X_1, \dots, X_m)$ and a set $I \subseteq \{1, \dots, m\}$ we write $X_I = (X_i)_{i \in I}$, and $\mathbb{F}_I$ for the closure of $k(T, X_I)$ in $\mathbb{F}$. An isomorphism of valued fields over $k$ is an isomorphism of fields $\sigma$ that is the identity on $k$ and satisfies $\nu_1 \circ \sigma = \nu$.

For the fields with spectator coordinates we use the notation of Definition 6.16.2 and of Section 6.16: the base $\mathbb{F}_0$ of rational rank $m_0$ with the value group $\Gamma_0$, the finite set $J$, the weights $w$ independent modulo $\Gamma_0 \otimes \mathbb{Q}$, the field $\mathbb{F}_0\langle y\rangle$, the distance $d_0$, the set $D_0$ of the distances of $\mathbb{F}_0$, the numbers $e_a(s)$, the set $A(s)$ and the ties. Sections 6.21, 6.24 and 6.25 write $z$ for the spectator coordinates, and we use both letters. We write $d(s) = \operatorname{dist}(s, \mathbb{F}^p)$, and $\parallel$ for the relation of Definition 6.22.1. We use the facts (F1) and (F4) of Section 6.1, (P1) to (P3) of Section 6.11, (P4) of Section 6.12, (P5) of Section 6.13, (D1) and (D2) of Section 6.15, and (E1) of Section 6.16.

We name the hypotheses that some statements use.

- (G) The readings (G1) to (G4) of Section 6.13. Under (G), Corollary 6.13.10 holds, with its status: it depends on the quoted Theorem 6.13.4 and Proposition 6.13.5 and on these readings, through Theorem 6.13.9.
- (U2) (UP) for $m = 2$, in the form of Remark 6.11.14, part 2, as in Section 6.24. Its status is that of Remark 6.11.14, part 2: a consequence of Theorem 3.48.7, Proposition 3.50.7 and Theorem 6.11.10, part 3. Theorem 3.48.7 depends on the results of Cossart and Piltant and of Cossart, Jannsen and Saito that Section 3.48 quotes. Proposition 3.50.7 uses Theorem 3.47.2 in case (a) when the value group is not finitely generated.
- (B1) For a base $\mathbb{F}_0$ of rational rank one: $\Gamma_0 = p\Gamma_0$, as in Sections 6.21 and 6.24.

Each statement names the hypotheses that it uses. A statement that names none of them uses none of them.

**Lemma 6.26.1 (transport by an isomorphism of fields).** Let $(L, \nu)$ and $(L_1, \nu_1)$ be valued fields with $k \subseteq L$ and $k \subseteq L_1$. Let $\sigma \colon L \to L_1$ be an isomorphism of fields with $\sigma(k) = k$, and let $\lambda > 0$ be a real number with $\nu_1 \circ \sigma = \lambda\nu$.

1. $L$ is a rational complete field of rational rank $m$ if and only if $L_1$ is one. In this case $\sigma$ maps each rational coordinate system of $L$ to a rational coordinate system of $L_1$, $\sigma(L^p) = L_1^p$, and $L$ is of the analytic regime if and only if $L_1$ is of the analytic regime.
2. Let $L$ and $L_1$ be rational complete fields of the analytic regime, and let $s \in L \setminus L^p$. Then $\sigma(s) \notin L_1^p$, $\sigma(L^p(s)) = L_1^p(\sigma(s))$, and $s \in \mathcal{S}(L)$ if and only if $\sigma(s) \in \mathcal{S}(L_1)$. So $\sigma(\mathcal{S}(L)) = \mathcal{S}(L_1)$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Definition 6.11.7 and (P2), with their status.

This statement is not in Lean.

*Proof.* (1) The map $\sigma^{-1}$ satisfies $\nu \circ \sigma^{-1} = \lambda^{-1}\nu_1$ and $\sigma^{-1}(k) = k$. So it is enough to show that the properties of $L$ give the properties of $L_1$. Let $L$ be a rational complete field of rational rank $m$, with a rational coordinate system $(T, X)$. For $a, b \in L$ we have $\nu_1(\sigma(a) - \sigma(b)) = \lambda\nu(a - b)$. So $\sigma$ maps Cauchy sequences to Cauchy sequences and limits to limits, and $L_1$ is complete. The value group of $L_1$ is $\lambda\Gamma_L \subseteq \mathbb{R}$, so $\nu_1$ has rank one and the rational rank of its value group is $m$. For $c \in k^\times$ we have $\sigma^{-1}(c) \in k^\times$, so $\nu_1(c) = \lambda\nu(\sigma^{-1}(c)) = 0$, and $\nu_1$ is trivial on $k$. The map $\sigma$ maps the valuation ring of $L$ onto the valuation ring of $L_1$ and the maximal ideal onto the maximal ideal. Each element $b$ of the valuation ring of $L_1$ has $\sigma^{-1}(b) - c$ in the maximal ideal for some $c \in k$, because the residue field of $L$ is $k$, so $b - \sigma(c)$ is in the maximal ideal, and $\sigma(c) \in k$. So the residue field of $L_1$ is $k$. The map $\sigma$ restricts to an isomorphism $k(T, X) \to k(\sigma(T), \sigma(X))$ that maps $k$ onto $k$. A nonzero polynomial relation over $k$ among $\sigma(T), \sigma(X)$ gives, when we apply $\sigma^{-1}$ to it and to its coefficients, a nonzero polynomial relation over $k$ among $T, X$. So $\sigma(T), \sigma(X)$ are algebraically independent over $k$. The values $\nu_1(\sigma(X_i)) = \lambda\nu(X_i)$ are linearly independent over $\mathbb{Q}$. For $h \in L_1$ and $e \in k(T, X)$ we have $\nu_1(h - \sigma(e)) = \lambda\nu(\sigma^{-1}(h) - e)$, so $k(\sigma(T), \sigma(X))$ is dense in $L_1$. So $L_1$ is a rational complete field of rational rank $m$, and $(\sigma(T), \sigma(X))$ is a rational coordinate system of $L_1$. We have $\sigma(L^p) = \sigma(L)^p = L_1^p$, and $\sigma$ maps a basis of $L$ over $L^p$ to a basis of $L_1$ over $L_1^p$. So $[L_1 : L_1^p] = [L : L^p]$.

(2) Since $\sigma(L^p) = L_1^p$ and $s \notin L^p$, we have $\sigma(s) \notin L_1^p$ and $\sigma(L^p(s)) = L_1^p(\sigma(s))$. Put $\theta = s^{1/p}$ and $\theta_1 = \sigma(s)^{1/p}$. By (P2), $L(\theta) \cong L[Y]/(Y^p - s)$ and $L_1(\theta_1) \cong L_1[Y]/(Y^p - \sigma(s))$. The map of $L[Y]$ to $L_1[Y]$ that applies $\sigma$ to the coefficients maps $Y^p - s$ to $Y^p - \sigma(s)$. So it gives an isomorphism of fields $\tilde\sigma \colon L(\theta) \to L_1(\theta_1)$ that extends $\sigma$. Let $\nu'$ and $\nu'_1$ be the valuations of $L(\theta)$ and $L_1(\theta_1)$ of (P2). Then $\lambda^{-1}\nu'_1 \circ \tilde\sigma$ is a valuation of $L(\theta)$ that extends $\lambda^{-1}\nu_1 \circ \sigma = \nu$, so it is $\nu'$ by (P2). Part 1 for $\tilde\sigma$ shows that $L(\theta)$ is a rational complete field of rational rank $m$ if and only if $L_1(\theta_1)$ is one. This is the claim. $\square$

We use two cases of the lemma. An isomorphism of valued fields over $k$ has $\lambda = 1$. For $s \in \mathbb{F} \setminus \mathbb{F}^p$ put $\theta = s^{1/p}$. Then $\mathbb{F}(\theta) = \mathbb{F}[\theta]$, so $\mathbb{F}(\theta)^p = \mathbb{F}^p[s] = \mathbb{F}^p(s)$, and the Frobenius map $x \mapsto x^p$ is an isomorphism of fields $\mathbb{F}(\theta) \to \mathbb{F}^p(s)$. It maps $k$ onto $k$, because $k$ is perfect, and it multiplies the values by $p$. So it is a map of the lemma with $\lambda = p$.

### Subfields generated by a part of a coordinate system

**Proposition 6.26.2 (the subfield of a part of a system).** Let $m \ge 2$, let $(T, X)$ be a system of $\mathbb{F}$, and let $I \subseteq \{1, \dots, m\}$ with $1 \le |I| \le m - 1$. Assume that the group $\Gamma_{k(T, X_I)}$ has the rational rank $|I|$. Put $n = |I|$, $J = \{1, \dots, m\} \setminus I$ and $w_j = \nu(X_j)$ for $j \in J$.

1. The field $\mathbb{F}_I$ is a rational complete field of rational rank $n$ of the analytic regime, with the rational coordinate system $(T, X_I)$, and $(T, X_I)$ is a $p$-basis of $\mathbb{F}_I$.
2. $\Gamma_{\mathbb{F}_I} \otimes \mathbb{Q} = \sum_{i \in I}\mathbb{Q}\nu(X_i)$, and the family $w = (w_j)_{j \in J}$ is independent modulo $\Gamma_{\mathbb{F}_I} \otimes \mathbb{Q}$.
3. The family $X_J$ is algebraically independent over $\mathbb{F}_I$, and the valuation $\nu$ on $\mathbb{F}_I(X_J)$ is the valuation of Lemma 6.16.1, part 2, with the weights $w$. There is exactly one isomorphism of valued fields $\mathbb{F}_I\langle y\rangle \to \mathbb{F}$ over $\mathbb{F}_I$ with $y_j \mapsto X_j$ for $j \in J$, where $\mathbb{F}_I\langle y\rangle$ is the field of Definition 6.16.2 for the base $\mathbb{F}_I$ and the weights $w$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on (F1), (F4), (P1), Lemma 6.11.9, part 1, Lemma 6.16.1 and Definition 6.16.2, with their status.

This statement is not in Lean.

*Proof.* (1) The field $\mathbb{F}_I$ is closed in the complete field $\mathbb{F}$, so it is complete. The valuation $\nu$ on $\mathbb{F}_I$ has real values, so it has rank one, and it is trivial on $k$. The residue field of $\mathbb{F}_I$ contains $k$ and lies in the residue field $k$ of $\mathbb{F}$, so it is $k$. The field $k(T, X_I)$ is dense in $\mathbb{F}_I$, so $\Gamma_{\mathbb{F}_I} = \Gamma_{k(T, X_I)}$ by (F4), and its rational rank is $n$. The elements $T, X_I$ are algebraically independent over $k$, and the values $\nu(X_i)$ with $i \in I$ are linearly independent over $\mathbb{Q}$. So $\mathbb{F}_I$ is a rational complete field of rational rank $n$ with the rational coordinate system $(T, X_I)$. By (P1), $\mathbb{F}_I^p$ is complete. The field $\mathbb{F}_I^p(T, X_I)$ is finite over $\mathbb{F}_I^p$, because $T^p$ and the $X_i^p$ lie in $\mathbb{F}_I^p$. By (F1) it is complete, so it is closed in $\mathbb{F}_I$. It contains $k(T, X_I)$, because $k = k^p \subseteq \mathbb{F}_I^p$. So $\mathbb{F}_I^p(T, X_I) = \mathbb{F}_I$, and $[\mathbb{F}_I : \mathbb{F}_I^p] \le p^{n+1}$. By Lemma 6.11.9, part 1, $(T, X)$ is a $p$-basis of $\mathbb{F}$. So the monomials $T^{a_0}X_I^a$ with all exponents in $\{0, \dots, p - 1\}$ are linearly independent over $\mathbb{F}^p$, and so over the subfield $\mathbb{F}_I^p$. There are $p^{n+1}$ of them. So $[\mathbb{F}_I : \mathbb{F}_I^p] = p^{n+1}$, the field $\mathbb{F}_I$ is of the analytic regime, and $(T, X_I)$ is a $p$-basis of $\mathbb{F}_I$.

(2) The space $\Gamma_{\mathbb{F}_I} \otimes \mathbb{Q}$ has the dimension $n$, and it contains the $n$ linearly independent values $\nu(X_i)$ with $i \in I$. So it is their span. Let $c \in \mathbb{Z}^J$ with $c \cdot w \in \Gamma_{\mathbb{F}_I} \otimes \mathbb{Q}$. Then $\sum_{j \in J}c_j\nu(X_j) = \sum_{i \in I}q_i\nu(X_i)$ with $q_i \in \mathbb{Q}$. The values $\nu(X_1), \dots, \nu(X_m)$ are linearly independent over $\mathbb{Q}$, so $c = 0$.

(3) By parts 1 and 2, the data $\mathbb{F}_I$, $(T, X_I)$, $J$ and $w$ satisfy the conditions of Definition 6.16.2. Lemma 6.16.1, part 4, with $K = \mathbb{F}_I$, $M = \mathbb{F}$ and $y' = X_J$ shows that $X_J$ is algebraically independent over $\mathbb{F}_I$ and that $\nu$ on $\mathbb{F}_I(X_J)$ is the valuation of Lemma 6.16.1, part 2. So the map $\mathbb{F}_I(y) \to \mathbb{F}_I(X_J)$ over $\mathbb{F}_I$ with $y_j \mapsto X_j$ is an isomorphism of valued fields. The field $\mathbb{F}_I(X_J)$ contains $k(T, X)$, so it is dense in $\mathbb{F}$, and $\mathbb{F}$ is complete. So $\mathbb{F}$ is a completion of $\mathbb{F}_I(X_J)$, and $\mathbb{F}_I\langle y\rangle$ is a completion of $\mathbb{F}_I(y)$. By the uniqueness of the completion [Kuh-book], the isomorphism has exactly one extension to an isomorphism of valued fields $\mathbb{F}_I\langle y\rangle \to \mathbb{F}$. An isomorphism of valued fields is continuous, and $\mathbb{F}_I(y)$ is dense in $\mathbb{F}_I\langle y\rangle$, so each isomorphism of valued fields over $\mathbb{F}_I$ with $y_j \mapsto X_j$ is this extension. $\square$

**Lemma 6.26.3 (the rank condition goes up).** Let $(T, X)$ be a system of $\mathbb{F}$, and let $I \subseteq I' \subseteq \{1, \dots, m\}$ with $I \ne \emptyset$. Assume that $\Gamma_{k(T, X_I)}$ has the rational rank $|I|$. Then $\Gamma_{k(T, X_{I'})}$ has the rational rank $|I'|$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.16.1, with its status.

This statement is not in Lean.

*Proof.* If $I' = I$, there is nothing to prove. Otherwise put $K = k(T, X_I)$ with the valuation $\nu$, which has real values. As in the proof of Proposition 6.26.2, part 2, $\Gamma_K \otimes \mathbb{Q}$ is the span of the values $\nu(X_i)$ with $i \in I$, and the values $\nu(X_j)$ with $j \in I' \setminus I$ are independent modulo $\Gamma_K \otimes \mathbb{Q}$. By Lemma 6.16.1, part 4, with $M = \mathbb{F}$ and $y' = X_{I' \setminus I}$, the valuation $\nu$ on $K(X_{I' \setminus I}) = k(T, X_{I'})$ is the valuation of Lemma 6.16.1, part 2. By that part its value group is $\Gamma_K \oplus \bigoplus_{j \in I' \setminus I}\mathbb{Z}\nu(X_j)$. Its rational rank is $|I| + |I' \setminus I| = |I'|$. $\square$

**Lemma 6.26.4 (each member can be the first member).** Let $(T, X)$ be a system of $\mathbb{F}$, and let $i \in \{1, \dots, m\}$. Then there is an integer $N$ such that $(X_i, X')$, with $X'_i = TX_i^N$ and $X'_j = X_j$ for $j \ne i$, is a system of $\mathbb{F}$. So each member $y$ of a system $(T, X)$ is the first member of a system $(y, X'')$ with $k(y, X'') = k(T, X)$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Remark 6.12.5, part 2, with its status.

This statement is not in Lean.

*Proof.* The space $\Gamma \otimes \mathbb{Q}$ has the dimension $m$, and it contains the $m$ linearly independent values $\nu(X_j)$. So $\nu(T) = \sum_jq_j\nu(X_j)$ with $q_j \in \mathbb{Q}$. Choose an integer $N$ with $N \ne -q_i$. Then $\nu(X'_i) = (q_i + N)\nu(X_i) + \sum_{j \ne i}q_j\nu(X_j)$. Let $c \in \mathbb{Z}^m$ with $\sum_jc_j\nu(X'_j) = 0$. The coefficient of $\nu(X_i)$ in this sum is $c_i(q_i + N)$, so $c_i = 0$, and then $c_j = 0$ for $j \ne i$. So the values $\nu(X'_1), \dots, \nu(X'_m)$ are linearly independent over $\mathbb{Q}$. Also $T = X'_iX_i^{-N}$, so $k(X_i, X') = k(T, X)$. By Remark 6.12.5, part 2, $(X_i, X')$ is a system. For the member $y = T$ we take $(T, X)$ itself. $\square$

### The essential rank

**Definition 6.26.5 (the essential rank).** Let $(T, X)$ be a system of $\mathbb{F}$, and let $I \subseteq \{1, \dots, m\}$ with $I \ne \emptyset$. The rational rank of $\Gamma_{k(T, X_I)}$ is at least $|I|$, because the values $\nu(X_i)$ with $i \in I$ are linearly independent over $\mathbb{Q}$. We say that $I$ is *essential* for $(T, X)$ if this rational rank is $|I|$. The *essential rank* $\operatorname{er}(\mathbb{F})$ is the least number $|I|$, where $(T, X)$ runs over the systems of $\mathbb{F}$ and $I$ over the sets that are essential for $(T, X)$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Definition 6.11.7 and (F4), with their status.

This statement is not in Lean.

The set $I = \{1, \dots, m\}$ is essential for each system: $k(T, X)$ is dense in $\mathbb{F}$, so $\Gamma_{k(T, X)} = \Gamma$ by (F4), and its rational rank is $m$. So $1 \le \operatorname{er}(\mathbb{F}) \le m$, and $\operatorname{er}(\mathbb{F}) = 1$ if $m = 1$.

**Remark 6.26.6 (the condition depends on the system).** Let $\mathbb{F}_0$ be a rational complete field of rational rank one of the analytic regime with a positive system $(T_0, X_1)$, which exists by the text before Lemma 6.12.3. Let $J = \{1\}$, and let $\beta \in \mathbb{R}$ with $\beta > \nu(X_1)$ and $\beta \notin \mathbb{Q}\nu(X_1) = \Gamma_0 \otimes \mathbb{Q}$. Let $\mathbb{F} = \mathbb{F}_0\langle y\rangle$ with the weight $\beta$, so $m = 2$. By Proposition 6.16.4, part 1, $(T_0, X_1, y)$ is a system of $\mathbb{F}$. The set $\{1\}$ is essential for it, because $k(T_0, X_1)$ is dense in $\mathbb{F}_0$ and so $\Gamma_{k(T_0, X_1)} = \Gamma_0$ by (F4). So $\operatorname{er}(\mathbb{F}) = 1$. Choose an integer $N \ge 1$ with $N\nu(X_1) + \nu(T_0) > \beta$, and put $T = X_1 + X_1^NT_0 + y$. Then $k(T, X_1, y) = k(T_0, X_1, y)$, so $(T, X_1, y)$ is a system by Remark 6.12.5, part 2. For this system no set with one element is essential. Indeed, $\nu(T - X_1) = \nu(X_1^NT_0 + y) = \beta$, so $\Gamma_{k(T, X_1)}$ contains $\nu(X_1)$ and $\beta$, which are linearly independent over $\mathbb{Q}$. Also $\nu(T - y) = \nu(X_1 + X_1^NT_0) = \nu(X_1)$, because $N\nu(X_1) + \nu(T_0) > \nu(X_1)$, so $\Gamma_{k(T, y)}$ contains $\nu(X_1)$ and $\beta$ as well. So the sets that are essential for a system depend on the system, and Definition 6.26.5 takes the least value over all systems.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Proposition 6.16.4, part 1, Remark 6.12.5, part 2, and (F4), with their status.

This statement is not in Lean.

**Proposition 6.26.7 (the essential rank and the spectator coordinates).** Let $m \ge 2$ and $1 \le r \le m - 1$. These are equivalent.

1. $\operatorname{er}(\mathbb{F}) \le r$.
2. There are a rational complete field $\mathbb{F}_0$ of rational rank $r$ of the analytic regime, a set $J$ with $|J| = m - r$, weights $w \in \mathbb{R}^J$ independent modulo $\Gamma_0 \otimes \mathbb{Q}$, and an isomorphism of valued fields $\mathbb{F}_0\langle y\rangle \to \mathbb{F}$ over $k$.
3. There are a closed subfield $\mathbb{F}_0 \subseteq \mathbb{F}$ that is, with the restriction of $\nu$, a rational complete field of rational rank $r$ of the analytic regime, and a family $z \in \mathbb{F}^J$ with $|J| = m - r$, such that the values $\nu(z_j)$ are independent modulo $\Gamma_{\mathbb{F}_0} \otimes \mathbb{Q}$ and $\mathbb{F}_0(z)$ is dense in $\mathbb{F}$.

Also these claims hold.

4. $\operatorname{er}(\mathbb{F}) = m$ if and only if $\mathbb{F}$ is not isomorphic, as a valued field over $k$, to a field $\mathbb{F}_0\langle y\rangle$ of Definition 6.16.2.
5. Let $\sigma \colon \mathbb{F} \to \mathbb{F}_1$ be as in Lemma 6.26.1. Then $\operatorname{er}(\mathbb{F}) = \operatorname{er}(\mathbb{F}_1)$.
6. For each field $\mathbb{F}_0\langle y\rangle$ of Definition 6.16.2 we have $\operatorname{er}(\mathbb{F}_0\langle y\rangle) \le \operatorname{er}(\mathbb{F}_0)$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.26.1, Proposition 6.26.2, Lemma 6.26.3, Lemma 6.16.1, Proposition 6.16.4, part 1, (F4) and the uniqueness of the completion [Kuh-book], with their status.

This statement is not in Lean.

*Proof.* (1) gives (3). Let $(T, X)$ be a system and $I$ an essential set for it with $|I| = \operatorname{er}(\mathbb{F}) \le r$. Choose $I' \supseteq I$ with $|I'| = r$. By Lemma 6.26.3, $I'$ is essential. Since $r \le m - 1$, Proposition 6.26.2 applies to $I'$. Put $\mathbb{F}_0 = \mathbb{F}_{I'}$ and $z = X_J$ with $J = \{1, \dots, m\} \setminus I'$. By Proposition 6.26.2, parts 1 and 2, these satisfy (3), and $\mathbb{F}_0(z)$ contains $k(T, X)$, so it is dense in $\mathbb{F}$.

(3) gives (2). The data $\mathbb{F}_0$, $J$ and $w = (\nu(z_j))_j$ satisfy the conditions of Definition 6.16.2. By Lemma 6.16.1, part 4, with $K = \mathbb{F}_0$, $M = \mathbb{F}$ and $y' = z$, the family $z$ is algebraically independent over $\mathbb{F}_0$, and $\nu$ on $\mathbb{F}_0(z)$ is the valuation of Lemma 6.16.1, part 2. As in the proof of Proposition 6.26.2, part 3, the uniqueness of the completion gives an isomorphism of valued fields $\mathbb{F}_0\langle y\rangle \to \mathbb{F}$ over $\mathbb{F}_0$ with $y_j \mapsto z_j$. It is the identity on $k \subseteq \mathbb{F}_0$.

(2) gives (1). Let $\sigma \colon \mathbb{F}_0\langle y\rangle \to \mathbb{F}$ be the isomorphism, and let $(T, X)$ be a system of $\mathbb{F}_0$, with $r$ elements $X_i$. By Proposition 6.16.4, part 1, $(T, X, y)$ is a system of $\mathbb{F}_0\langle y\rangle$. By Lemma 6.26.1, part 1, with $\lambda = 1$, the family $(\sigma(T), \sigma(X), \sigma(y))$ is a system of $\mathbb{F}$. Let $I$ be the set of the indices of the elements $\sigma(X_i)$. The map $\sigma$ maps $k(T, X)$ onto $k(\sigma(T), \sigma(X))$ and keeps the values. By (F4), $\Gamma_{k(T, X)} = \Gamma_0$, which has the rational rank $r$. So $I$ is essential, and $\operatorname{er}(\mathbb{F}) \le |I| = r$.

(4) If $\operatorname{er}(\mathbb{F}) \le m - 1$, then (1) with $r = \operatorname{er}(\mathbb{F})$ gives (2). Conversely, let $\mathbb{F}$ be isomorphic to $\mathbb{F}_0\langle y\rangle$, where $\mathbb{F}_0$ has the rational rank $m_0 \ge 1$. By Proposition 6.16.4, part 1, $m = m_0 + |J|$, so $1 \le m_0 \le m - 1$, and (2) gives (1) with $r = m_0$.

(5) By Lemma 6.26.1, part 1, for $\sigma$ and for $\sigma^{-1}$, the map $\sigma$ gives a bijection between the systems of $\mathbb{F}$ and of $\mathbb{F}_1$. It maps $k(T, X_I)$ onto $k(\sigma(T), \sigma(X_I))$, and it multiplies the values by $\lambda$, so the two value groups have the same rational rank. So the essential sets correspond, and the essential ranks are equal.

(6) Put $\mathbb{F} = \mathbb{F}_0\langle y\rangle$, $m = m_0 + |J|$ and $r_0 = \operatorname{er}(\mathbb{F}_0)$. If $r_0 = m_0$, then (2) gives (1) for $\mathbb{F}$ with $r = m_0$ and the identity map, so $\operatorname{er}(\mathbb{F}) \le m_0$. Let $r_0 < m_0$. Then $m_0 \ge 2$, and (1) gives (3) for $\mathbb{F}_0$ with $r = r_0$: there are a closed subfield $\mathbb{F}_1 \subseteq \mathbb{F}_0$ of rational rank $r_0$ of the analytic regime and $z_1 \in \mathbb{F}_0^{J_1}$ with values independent modulo $\Gamma_{\mathbb{F}_1} \otimes \mathbb{Q}$ and $\mathbb{F}_1(z_1)$ dense in $\mathbb{F}_0$. The field $\mathbb{F}_1$ is complete, so it is closed in $\mathbb{F}$. By Lemma 6.16.1, parts 4 and 2, with $K = \mathbb{F}_1$ and $M = \mathbb{F}_0$, and by (F4), $\Gamma_0 = \Gamma_{\mathbb{F}_1} \oplus \bigoplus_{j \in J_1}\mathbb{Z}\nu(z_{1,j})$. Let $c \in \mathbb{Z}^{J_1}$ and $c' \in \mathbb{Z}^J$ with $c \cdot \nu(z_1) + c' \cdot w \in \Gamma_{\mathbb{F}_1} \otimes \mathbb{Q}$. Then $c' \cdot w \in \Gamma_0 \otimes \mathbb{Q}$, so $c' = 0$, and then $c = 0$. So the values of the family $(z_1, y)$ are independent modulo $\Gamma_{\mathbb{F}_1} \otimes \mathbb{Q}$. By Proposition 6.16.4, part 1, for the dense subfield $E = \mathbb{F}_1(z_1)$ of $\mathbb{F}_0$, the field $E(y) = \mathbb{F}_1(z_1, y)$ is dense in $\mathbb{F}$. So $\mathbb{F}$ satisfies (3) with $r = r_0 \le m - 1$, the subfield $\mathbb{F}_1$ and the family $(z_1, y)$. By (3) and (2), (1) holds, and $\operatorname{er}(\mathbb{F}) \le r_0$. $\square$

So for $m \ge 2$ the fields $\mathbb{F}_0\langle z\rangle$ of Sections 6.16, 6.21, 6.24 and 6.25 are, up to isomorphism, the fields with $\operatorname{er}(\mathbb{F}) \le m - 1$, and a base of rational rank one gives exactly the fields with $\operatorname{er}(\mathbb{F}) = 1$.

**Proposition 6.26.8 (the essential rank and the value group).**

1. There is a group $\Gamma' \subseteq \mathbb{R}$ of rational rank $\operatorname{er}(\mathbb{F})$ with $\Gamma \cong \Gamma' \oplus \mathbb{Z}^{m - \operatorname{er}(\mathbb{F})}$. So $s_{\mathbb{F}} \ge m - \operatorname{er}(\mathbb{F})$, that is, $\operatorname{er}(\mathbb{F}) \ge m - s_{\mathbb{F}}$.
2. If $\Gamma = p\Gamma$, then $\operatorname{er}(\mathbb{F}) = m$.
3. If $m \ge 2$ and $\Gamma$ is finitely generated, then $\operatorname{er}(\mathbb{F}) \ge 2$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Proposition 6.26.7, Proposition 6.16.4, part 2, Lemma 6.11.9, part 1, Lemma 6.10.3 and (F4), with their status.

This statement is not in Lean.

*Proof.* (1) If $\operatorname{er}(\mathbb{F}) = m$, take $\Gamma' = \Gamma$. Let $r = \operatorname{er}(\mathbb{F}) \le m - 1$. By Proposition 6.26.7, $\mathbb{F}$ is isomorphic, as a valued field, to a field $\mathbb{F}_0\langle y\rangle$ with $\mathbb{F}_0$ of rational rank $r$ and $|J| = m - r$. An isomorphism of valued fields keeps the value group. By Proposition 6.16.4, part 2, $\Gamma = \Gamma_0 \oplus \bigoplus_{j \in J}\mathbb{Z}w_j$. Take $\Gamma' = \Gamma_0$. Then $\Gamma/p\Gamma \cong \Gamma_0/p\Gamma_0 \oplus (\mathbb{Z}/p\mathbb{Z})^{m-r}$, so $s_{\mathbb{F}} \ge m - r$.

(2) If $\Gamma = p\Gamma$, then $s_{\mathbb{F}} = 0$, and part 1 gives $\operatorname{er}(\mathbb{F}) \ge m$.

(3) Assume $\operatorname{er}(\mathbb{F}) = 1$. As in part 1, with $r = 1$, $\Gamma \cong \Gamma_0 \oplus \mathbb{Z}^{m-1}$, where $\Gamma_0$ is the value group of a rational complete field $\mathbb{F}_0$ of rational rank one of the analytic regime. The group $\Gamma_0$ is a quotient of the finitely generated group $\Gamma$, so it is finitely generated. It is a subgroup of $\mathbb{R}$ of rational rank one, so $\Gamma_0 = \mathbb{Z}\gamma$ with $\gamma > 0$. Let $(T_0, X_0)$ be a system of $\mathbb{F}_0$, and put $R = k(T_0, X_0)$. By Lemma 6.11.9, part 1, for $\mathbb{F}_0$, the field $R$ is in the Setting with $m = 1$, $\hat R = \mathbb{F}_0$, and $(T_0, X_0)$ is a $p$-basis of $\mathbb{F}_0$, so $[\mathbb{F}_0 : \mathbb{F}_0^p] = p^2$. By (F4), $\Gamma_R = \Gamma_0 = \mathbb{Z}\gamma$. Lemma 6.10.3 for $R$ gives a $p$-basis of $\hat R = \mathbb{F}_0$ with one element, so $[\mathbb{F}_0 : \mathbb{F}_0^p] = p$. This is a contradiction. $\square$

**Proposition 6.26.9 (bases whose distances lie in the rational span of the value group).** Let $\mathbb{F}_0$ be a rational complete field of rational rank $m_0$ of the analytic regime with $\mathcal{S}(\mathbb{F}_0) = \mathbb{F}_0 \setminus \mathbb{F}_0^p$ and $D_0 \subseteq \Gamma_0 \otimes \mathbb{Q}$. Then $\mathcal{S}(\mathbb{F}_0\langle y\rangle) = \mathbb{F}_0\langle y\rangle \setminus \mathbb{F}_0\langle y\rangle^p$ for each finite set $J \ne \emptyset$ and each family of weights $w$ independent modulo $\Gamma_0 \otimes \mathbb{Q}$. Each field $\mathbb{F}_0$ of Theorem 6.22.18 satisfies the two hypotheses, and it has $D_0 \subseteq \Gamma_0$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Remark 6.16.11, part 5, Theorem 6.16.10, Theorem 6.22.18, parts 2 and 3, Proposition 6.22.16, part 2, and (D1), with their status.

This statement is not in Lean.

*Proof.* By Remark 6.16.11, part 5, no element of $\mathbb{F}_0\langle y\rangle$ has a tie. By Theorem 6.16.10, which uses (UP) for $\mathbb{F}_0$, each element of $\mathbb{F}_0\langle y\rangle$ that is not a $p$-th power lies in $\mathcal{S}(\mathbb{F}_0\langle y\rangle)$. Let $\mathbb{F}_0$ be a field of Theorem 6.22.18. By its part 3, $\mathcal{S}(\mathbb{F}_0) = \mathbb{F}_0 \setminus \mathbb{F}_0^p$. Let $g \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$. By (D1), $d_0(g)$ is real. By Theorem 6.22.18, part 2, $d_0(g)$ is $\nu(\partial_Tg)$ or $\nu(\partial_ig) + 2w_i$ for some $i$, and this value is finite. So it is the value of a nonzero element of $\mathbb{F}_0$, or such a value plus $2w_i$. By Proposition 6.22.16, part 2, $2w_i \in \Gamma_0$. So $d_0(g) \in \Gamma_0$. $\square$

For the fields of Theorem 6.22.18 the proof uses Theorem 6.22.18 in place of Remark 6.11.14, part 2, so it does not use Theorem 3.48.7.

**Example 6.26.10 (the essential rank of the known fields).**

1. Let $\mathbb{F}$ be a field of Section 6.23 with $k$ algebraically closed and $m = 2$. By Proposition 6.23.13, part 4, it is a rational complete field of rational rank $2$ of the analytic regime. Its value group $\langle w, \mathbb{Z}^2\rangle$ is free of rank $2$, so $\operatorname{er}(\mathbb{F}) = 2$ by Proposition 6.26.8, part 3. It is not in the open class (Remark 6.23.27). For $m \ge 3$, Proposition 6.26.8, part 3, gives only $\operatorname{er}(\mathbb{F}) \ge 2$ for the fields of Section 6.23.
2. Let $\mathbb{F}$ be a field of Theorem 6.22.18, with $m \ge 2$. Sequences with $(\mathrm{G}_T)$ exist by Lemma 6.22.13, part 3. By Proposition 6.22.16, part 2, $\Gamma = p\Gamma$, so $\operatorname{er}(\mathbb{F}) = m$ by Proposition 6.26.8, part 2. This agrees with Proposition 6.22.16, part 6, by Proposition 6.26.7, part 4. The field is in the open class (Proposition 6.22.16, part 5).
3. Let $\mathbb{F}_0$ be a field of Theorem 6.22.18 with $m_0 \ge 2$, let $J$ be finite and not empty, and let $w$ be independent modulo $\Gamma_0 \otimes \mathbb{Q} = \sum_i\mathbb{Q}w_i$. Put $\mathbb{F} = \mathbb{F}_0\langle y\rangle$ and $m = m_0 + |J|$. By Proposition 6.16.4, part 5, $s_{\mathbb{F}} = 0 + |J| < m$, so $\mathbb{F}$ is in the open class. By Proposition 6.26.8, part 1, $\operatorname{er}(\mathbb{F}) \ge m - |J| = m_0$, and by Proposition 6.26.7, part 6, and part 2 of this example, $\operatorname{er}(\mathbb{F}) \le m_0$. So $\operatorname{er}(\mathbb{F}) = m_0$. By Proposition 6.26.9, $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$. For $m_0 = 2$ and $J = \{1\}$ this gives fields of the open class with $m = 3$ and $\operatorname{er}(\mathbb{F}) = 2$.
4. Let $m \ge 2$, and let $\hat F$ be the closure of the field $F$ of Corollary 6.10.17. By Remark 6.16.5, $\hat F = \mathbb{F}_1\langle x_2, \dots, x_m\rangle$ with $\mathbb{F}_1$ of rational rank one, so $\operatorname{er}(\hat F) = 1$ by Proposition 6.26.7 with $r = 1$. The fields of Example 6.16.13 have $\operatorname{er}(\mathbb{F}) = 1$ for the same reason, and they are in the open class.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Propositions 6.26.7, 6.26.8 and 6.26.9, Proposition 6.23.13, part 4, Remark 6.23.27, Lemma 6.22.13, part 3, Proposition 6.22.16, Proposition 6.16.4, part 5, Remark 6.16.5 and Example 6.16.13, with their status.

This statement is not in Lean.

So for $m = 3$ each value $1$, $2$ and $3$ of the essential rank occurs in the open class: $1$ by Example 6.16.13, $2$ by part 3 and $3$ by part 2. For each of these fields $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$, with the status of the statements named there. These fields are special fields, and they do not decide (UP) for $m = 3$.

**Example 6.26.11 (a tie over a base of rational rank 2).** Let $k$ be algebraically closed, and let $w_1, w_2$ and the field $K$ be as in Section 6.23 with $m = 2$. Choose a real number $r \notin \mathbb{Q}w_1 + \mathbb{Q}w_2$. By Corollary 6.23.10, part 3, with the class $0$ for each $l$, there are $a_l \in p\mathbb{Z}^2$ whose levels increase strictly with the supremum $\rho_\infty = r$. Take $c_l = 1$, put $\tau = \sum_lx^{a_l}$, and let $\mathbb{F}_2$ be the closure of $K(\tau)$, as in Section 6.23. Let $\Gamma_2 = \mathbb{Z}w_1 \oplus \mathbb{Z}w_2$ be its value group, and $d_2$ its distance.

1. $\mathbb{F}_2$ is a rational complete field of rational rank $2$ of the analytic regime with the system $(\tau, x_1, x_2)$, $\operatorname{er}(\mathbb{F}_2) = 2$, and $\mathbb{F}_2$ is not in the open class.
2. $d_2(\tau) = r \notin \Gamma_2 \otimes \mathbb{Q}$ and $d_2(x_1) = w_1$. So $\tau, x_1 \notin \mathbb{F}_2^p$.
3. Let $J = \{1\}$ and $\beta = (r - w_1)/p$. Then $\beta$ is independent modulo $\Gamma_2 \otimes \mathbb{Q}$. In $\mathbb{F} = \mathbb{F}_2\langle y\rangle$ with the weight $\beta$ the element $s = \tau + x_1y^p$ is not in $\mathbb{F}^p$, $d(s) = r$, and $s$ has the pure tie $A(s) = \{0, p\}$. This is the case of Problem 6.16.15 with $g = \tau$ and $g' = x_1$. For the weight $r$ in place of $\beta$, the element $\tau + y$ has a mixed tie (Proposition 6.16.19, part 2).
4. $\Gamma_{\mathbb{F}} = \mathbb{Z}w_1 \oplus \mathbb{Z}w_2 \oplus \mathbb{Z}\beta$ is free of rank $3 = m$. So $\mathbb{F}$ is not in the open class, $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$ by Proposition 6.12.1, part 2, and $\operatorname{er}(\mathbb{F}) = 2$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Corollary 6.23.10, Lemma 6.23.11, part 3, Proposition 6.23.13, part 4, Theorem 6.23.15, Remark 6.23.27, Lemma 6.16.7, Proposition 6.16.4, part 2, Proposition 6.16.19, part 2, Proposition 6.12.1, part 2, and Propositions 6.26.7 and 6.26.8, with their status.

This statement is not in Lean.

*Proof.* (1) The first claim is Proposition 6.23.13, part 4. The group $\Gamma_2$ is free of rank $2$, so $\operatorname{er}(\mathbb{F}_2) = 2$ by Proposition 6.26.8, part 3, and $s_{\mathbb{F}_2} = 2$, so $\mathbb{F}_2$ is not in the open class (Remark 6.23.27).

(2) All exponents of $\tau$ lie in $p\mathbb{Z}^2$, so $\tau^\circ = 0$. By Lemma 6.23.11, part 3, $\partial_T\tau = 1$. Theorem 6.23.15 gives $d_2(\tau) = \min(\nu(0), \nu(1) + r) = r$. The exponent $(1, 0)$ of $x_1$ is not in $p\mathbb{Z}^2$, so $x_1^\circ = x_1$, and $\partial_Tx_1 = 0$ because $x_1 \in K$. Theorem 6.23.15 gives $d_2(x_1) = \min(w_1, \infty) = w_1$. Both distances are finite, so $\tau, x_1 \notin \mathbb{F}_2^p$ by (E1). By the choice of $r$, $r \notin \Gamma_2 \otimes \mathbb{Q} = \mathbb{Q}w_1 + \mathbb{Q}w_2$.

(3) If $c\beta \in \Gamma_2 \otimes \mathbb{Q}$ with $c \in \mathbb{Z} \setminus \{0\}$, then $r = p\beta + w_1 \in \Gamma_2 \otimes \mathbb{Q}$, which is false. So $\beta$ is independent modulo $\Gamma_2 \otimes \mathbb{Q}$. The coefficients of $s$ are $g_0 = \tau$ and $g_p = x_1$, and the other coefficients are $0$. So $e_0(s) = d_2(\tau) = r$, $e_p(s) = d_2(x_1) + p\beta = w_1 + r - w_1 = r$, and $e_a(s) = \infty$ for the other $a$. By Lemma 6.16.7, parts 3 and 4, $s \notin \mathbb{F}^p$ and $d(s) = r$, so $A(s) = \{0, p\} \subseteq p\mathbb{Z}$. This is a pure tie, and $d_2(g) = d_2(g') + p\beta$ for $g = \tau$ and $g' = x_1$. The last claim is Proposition 6.16.19, part 2, for $g = \tau$, because $d_2(\tau) = r \notin \Gamma_2 \otimes \mathbb{Q}$.

(4) The first claim is Proposition 6.16.4, part 2. So $s_{\mathbb{F}} = 3 = m$, and Proposition 6.12.1, part 2, gives $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$. By Proposition 6.26.8, part 3, $\operatorname{er}(\mathbb{F}) \ge 2$, and by Proposition 6.26.7, part 6, $\operatorname{er}(\mathbb{F}) \le \operatorname{er}(\mathbb{F}_2) = 2$. $\square$

So ties occur over a base of rational rank $2$, and Problems 6.16.15 and 6.16.16 are not empty for $m_0 = 2$. The ties of this example are decided, but by Proposition 6.12.1, part 2, and not by a method for ties, because the field is not in the open class. This section gives no base of rational rank $2$ in the open class with essential rank $2$ that has a distance outside the rational span of its value group (Problem 6.26.30). Section 6.31 constructs one (Theorem 6.31.10).

**Corollary 6.26.12 (the fields of essential rank one).** Assume (G) and (U2). Let $m \ge 2$, and let $\mathbb{F}$ have $\operatorname{er}(\mathbb{F}) = 1$. Then $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Corollary 6.25.16, Proposition 6.26.7 and Lemma 6.26.1, with their status.

This statement is not in Lean.

*Proof.* By Proposition 6.26.7 with $r = 1$, there is an isomorphism of valued fields $\sigma \colon \mathbb{F}_0\langle z\rangle \to \mathbb{F}$ over $k$, with $\mathbb{F}_0$ of rational rank one of the analytic regime. By Corollary 6.25.16, which uses (G) and (U2), $\mathcal{S}(\mathbb{F}_0\langle z\rangle) = \mathbb{F}_0\langle z\rangle \setminus \mathbb{F}_0\langle z\rangle^p$. By Lemma 6.26.1, part 2, $\mathcal{S}(\mathbb{F}) = \sigma(\mathcal{S}(\mathbb{F}_0\langle z\rangle))$, and $\sigma$ maps the $p$-th powers onto the $p$-th powers. $\square$

For a field with $\operatorname{er}(\mathbb{F}) = 1$ the base $\mathbb{F}_0$ has the rational rank one, so $s_{\mathbb{F}_0} \le 1$ by Lemma 6.24.20. By Proposition 6.16.4, part 5, and because an isomorphism of valued fields keeps the value group, $\mathbb{F}$ is in the open class if and only if $\mathbb{F}_0$ is in it, that is, if and only if $\Gamma_0 = p\Gamma_0$, which is (B1). If (B1) fails, then $\mathcal{S}(\mathbb{F}_0\langle z\rangle) = \mathbb{F}_0\langle z\rangle \setminus \mathbb{F}_0\langle z\rangle^p$ by Corollary 6.24.21, so $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$ by Lemma 6.26.1, part 2, and this uses neither (G) nor (U2). Under (G), (B1) and (U2), Corollary 6.24.18 gives the claim of Corollary 6.26.12 except for the ties with three terms of that corollary. So, under (G) and (U2), each field of the open class for which (UP) is not known has $\operatorname{er}(\mathbb{F}) \ge 2$, and for $m = 3$ it has $\operatorname{er}(\mathbb{F}) \in \{2, 3\}$.

**Remark 6.26.13 (rational rank 3 and essential rank 2).** Let $m = 3$ and $\operatorname{er}(\mathbb{F}) = 2$.

1. By Proposition 6.26.7, $\mathbb{F}$ is isomorphic to $\mathbb{F}_2\langle y\rangle$ with a base $\mathbb{F}_2$ of rational rank $2$ and $J = \{1\}$. The base has $\operatorname{er}(\mathbb{F}_2) = 2$: if $\operatorname{er}(\mathbb{F}_2) = 1$, then $\operatorname{er}(\mathbb{F}) \le 1$ by Proposition 6.26.7, part 6. By Proposition 6.16.4, part 5, $\mathbb{F}$ is in the open class if and only if $s_{\mathbb{F}_2} \le 1$.
2. (UP) for $\mathbb{F}_2$ is (U2), with its status. For the bases of Theorem 6.22.18 it is also that theorem. With it, Theorem 6.16.10 gives $s \in \mathcal{S}(\mathbb{F}_2\langle y\rangle)$ for each $s \in \mathbb{F}_2\langle y\rangle \setminus \mathbb{F}_2\langle y\rangle^p$ with no tie, and Lemma 6.26.1, part 2, carries this to $\mathbb{F}$.
3. Assume (U2). If $D_2 \subseteq \Gamma_2 \otimes \mathbb{Q}$, then Proposition 6.26.9 gives $\mathcal{S}(\mathbb{F}_2\langle y\rangle) = \mathbb{F}_2\langle y\rangle \setminus \mathbb{F}_2\langle y\rangle^p$, and so $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$ by Lemma 6.26.1, part 2. For the bases of Theorem 6.22.18, (UP) for $\mathbb{F}_2$ is part 3 of that theorem, so (U2) is not needed there (Example 6.26.10, part 3).
4. If some distance of $\mathbb{F}_2$ lies outside $\Gamma_2 \otimes \mathbb{Q}$, then ties can occur (Proposition 6.16.19, part 2). By Proposition 6.19.14, parts 1 and 2, which hold for each $m_0$, a tie has $|A(s) \cap p\mathbb{Z}| \le 3$ and $|A(s)| \le 4$, and the distances of its terms in $p\mathbb{Z}$ lie in pairwise different cosets of $\Gamma_2 \otimes \mathbb{Q}$.
5. Ties over a base of rational rank $2$ occur (Example 6.26.11), but that base is not in the open class, and there (UP) holds by Proposition 6.12.1, part 2. In the open class a base $\mathbb{F}_2$ with $\operatorname{er}(\mathbb{F}_2) = 2$ and a distance outside $\Gamma_2 \otimes \mathbb{Q}$ exists. This is the answer to Problem 6.26.30, and Theorem 6.31.10 gives it. For such a base, Problems 6.16.15 and 6.16.16 with $m_0 = 2$ are open.
6. Under (U2), if each base $\mathbb{F}_2$ of the open class with $\operatorname{er}(\mathbb{F}_2) = 2$ has $D_2 \subseteq \Gamma_2 \otimes \mathbb{Q}$, then each field of the open class with $m = 3$ and $\operatorname{er}(\mathbb{F}) = 2$ has $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$, by part 3, Proposition 6.16.4, part 5, and Lemma 6.26.1, part 2. The hypothesis on the bases does not hold: the field of Theorem 6.31.10 is a base of the open class with essential rank $2$ and a distance outside the rational span of its value group. So this part gives no result.
7. For a countable field $k$, Steps 1 to 4 of the proof of Corollary 6.16.12, which do not use (UP) for the base, give a countable union of affine hyperplanes of $\mathbb{R}^J$ outside which the weights give no tie. Under (DIR) for $\mathbb{F}_2$ (Definition 6.26.22), Proposition 6.26.23 decides the mixed ties with two terms and a primitive vector, so the case $n = \pm 1$ of Problem 6.16.16.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. Parts 2, 3 and 6 use (U2), and part 7 uses (DIR) for $\mathbb{F}_2$. It depends on Propositions 6.26.7, 6.26.9 and 6.26.23, Lemma 6.26.1, part 2, Example 6.26.11, Proposition 6.16.4, part 5, Theorem 6.16.10, Proposition 6.16.19, part 2, Proposition 6.19.14, the proof of Corollary 6.16.12, Proposition 6.12.1, part 2, Theorem 6.22.18 and Remark 6.11.14, part 2, with their status.

This statement is not in Lean.

**Remark 6.26.14 (rational rank 3 and essential rank 3).** Let $m = 3$ and $\operatorname{er}(\mathbb{F}) = 3$. By Proposition 6.26.7, part 4, $\mathbb{F}$ is not isomorphic to a field $\mathbb{F}_0\langle y\rangle$, so the methods of Sections 6.16, 6.21, 6.24 and 6.25 do not apply to it. Each field with $\Gamma = p\Gamma$ has $\operatorname{er}(\mathbb{F}) = m$ (Proposition 6.26.8, part 2). Theorem 6.22.18 decides the fields of that theorem, that is, the fields of Section 6.22 with $m \ge 2$ and $(\mathrm{G}_T)$. If $\mathbb{F}$ is not in the open class, Proposition 6.12.1, part 2, decides it. The fields of Section 6.23 with $m = 3$ have $\operatorname{er}(\mathbb{F}) \in \{2, 3\}$ by Proposition 6.26.8, part 3, and they are not in the open class. For the other fields of the open class with $m = 3$ and $\operatorname{er}(\mathbb{F}) = 3$, the methods of this chapter do not decide (UP), and Theorem 7.14.1 proves it by another route. We know no such field with $s_{\mathbb{F}} \ge 1$ (Problem 6.26.31).

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. It depends on Propositions 6.26.7 and 6.26.8, Theorem 6.22.18 and Proposition 6.12.1, part 2, with their status.

This statement is not in Lean.

### The normal form condition

**Definition 6.26.15 (the normal form condition).** Let $s \in \mathbb{F} \setminus \mathbb{F}^p$. We say that (NF) *holds for* $s$ if the field $\mathbb{F}^p(s)$ contains a member of a system of $\mathbb{F}$. We say that $\mathbb{F}$ satisfies (NF) if each field $E$ with $\mathbb{F}^p \subseteq E \subseteq \mathbb{F}$ and $[E : \mathbb{F}^p] = p$ contains a member of a system of $\mathbb{F}$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Definition 6.11.7 and (P5), with their status.

This statement is not in Lean.

Let $E$ be a field with $\mathbb{F}^p \subseteq E \subseteq \mathbb{F}$ and $[E : \mathbb{F}^p] = p$, and let $s \in E \setminus \mathbb{F}^p$. By (P5), $[\mathbb{F}^p(s) : \mathbb{F}^p] = p$, so $E = \mathbb{F}^p(s)$. So $\mathbb{F}$ satisfies (NF) if and only if (NF) holds for each $s \in \mathbb{F} \setminus \mathbb{F}^p$. If a member $y$ of a system lies in $\mathbb{F}^p(s)$, then $y \notin \mathbb{F}^p$, and $\mathbb{F}^p(s) = \mathbb{F}^p(y)$ by (P5).

**Proposition 6.26.16 (forms of the normal form condition).** Let $s \in \mathbb{F} \setminus \mathbb{F}^p$, put $E = \mathbb{F}^p(s)$ with the restriction of $\nu$, and let $\mathbb{F}' = \mathbb{F}(s^{1/p})$ with the valuation of (P2).

1. $s \in \mathcal{S}$ if and only if $E$ is a rational complete field of rational rank $m$.
2. These are equivalent: (a) (NF) holds for $s$; (b) $\mathbb{F}'$ is a rational complete field of rational rank $m$ with a rational coordinate system that has $m$ members in $\mathbb{F}$; (c) $E$ is a rational complete field of rational rank $m$ with a rational coordinate system that has $m$ members in $\mathbb{F}^p$.
3. Let $\sigma \colon \mathbb{F} \to \mathbb{F}_1$ be as in Lemma 6.26.1. Then (NF) holds for $s$ if and only if it holds for $\sigma(s)$. So $\mathbb{F}$ satisfies (NF) if and only if $\mathbb{F}_1$ satisfies it.
4. $\mathbb{F}$ satisfies (NF) if and only if it satisfies the sufficient condition after Problem 6.11.13: for each $s \in \mathbb{F} \setminus \mathbb{F}^p$ there are an automorphism $\varphi$ of the valued field $\mathbb{F}$ over $k$ and a system $(T', X')$ with $\mathbb{F}^p(\varphi(s)) = \mathbb{F}^p(T')$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemmas 6.26.1 and 6.26.4, (F1), (P1), (P2), (P5) and Lemma 6.11.9, part 1, with their status.

This statement is not in Lean.

*Proof.* (1) By the text after Lemma 6.26.1, the Frobenius map $\Phi \colon \mathbb{F}' \to E$, $x \mapsto x^p$, is an isomorphism of fields with $\Phi(k) = k$ that multiplies the values by $p$. Lemma 6.26.1, part 1, for $\Phi$ shows that $\mathbb{F}'$ is a rational complete field of rational rank $m$ if and only if $E$ is one. This is the claim, by the definition of $\mathcal{S}$.

(2) (a) gives (c). Let $y \in E$ be a member of a system. By Lemma 6.26.4 there is a system $(y, X')$ of $\mathbb{F}$, and $E = \mathbb{F}^p(y)$ by (P5). By (P1), $\mathbb{F}^p$ is complete, and $E$ is finite over $\mathbb{F}^p$, so $E$ is complete by (F1). The valuation on $E$ has real values and is trivial on $k$, and $k = k^p \subseteq E$. The residue field of $E$ lies between $k$ and $k$. We have $p\Gamma \subseteq \Gamma_E \subseteq \Gamma$, so $\Gamma_E$ has the rational rank $m$. The field $k(y, X')$ is algebraic over $k(y, X'^p)$, with $X'^p = (X_i'^p)_i$, so $y, X'^p$ are algebraically independent over $k$, and the values $p\nu(X'_i)$ are linearly independent over $\mathbb{Q}$. Each $e \in E$ is $e = \sum_{i < p}c_i^py^i$ with $c_i \in \mathbb{F}$. The field $k(y, X')$ is dense in $\mathbb{F}$, and $\nu(c^p - h^p) = p\nu(c - h)$, so $k(y^p, X'^p)$ is dense in $\mathbb{F}^p$. For a real $\Lambda$ choose $e_i \in k(y^p, X'^p)$ with $\nu(c_i^p - e_i) + i\nu(y) > \Lambda$. Then $\nu(e - \sum_ie_iy^i) > \Lambda$, and $\sum_ie_iy^i \in k(y, X'^p)$. So $k(y, X'^p)$ is dense in $E$, and $(y, X'^p)$ is a system of $E$ with $m$ members in $\mathbb{F}^p$.

(c) gives (b). The map $\Phi^{-1} \colon E \to \mathbb{F}'$ is an isomorphism of fields with $\Phi^{-1}(k) = k$ that multiplies the values by $p^{-1}$. By Lemma 6.26.1, part 1, $\mathbb{F}'$ is a rational complete field of rational rank $m$, and $\Phi^{-1}$ maps the system of $E$ to a system of $\mathbb{F}'$. A member $e \in \mathbb{F}^p$ goes to $e^{1/p} \in \mathbb{F}$.

(b) gives (a). Let $\eta = (\eta_0, \dots, \eta_m)$ be a system of $\mathbb{F}'$ with $\eta_j \in \mathbb{F}$ for $j \ne j_0$. The field $\mathbb{F}$ is complete, so it is closed in $\mathbb{F}'$. If also $\eta_{j_0} \in \mathbb{F}$, then $\mathbb{F}$ contains the dense subfield $k(\eta)$ of $\mathbb{F}'$, and $\mathbb{F} = \mathbb{F}'$, which is false by (P2). So $\eta_{j_0} \notin \mathbb{F}$. Let $\eta^*$ be the family $\eta$ with $\eta_{j_0}$ replaced by $\eta_{j_0}^p$. Then $\eta_{j_0}^p \in \mathbb{F}'^p = E \subseteq \mathbb{F}$. Let $C$ be the closure of $k(\eta^*)$ in $\mathbb{F}'$. Then $C \subseteq \mathbb{F}$. The field $C(\eta_{j_0})$ is finite over the complete field $C$, of degree at most $p$, so it is complete and closed by (F1), and it contains the dense subfield $k(\eta)$. So $C(\eta_{j_0}) = \mathbb{F}'$, and $[\mathbb{F}' : C] \le p = [\mathbb{F}' : \mathbb{F}]$. Since $C \subseteq \mathbb{F}$, we get $C = \mathbb{F}$. The field $k(\eta)$ is algebraic over $k(\eta^*)$, so $\eta^*$ is algebraically independent over $k$. The values of the members of $\eta^*$ after the first one are the values of $\eta$, with one of them multiplied by $p$ if $j_0 \ge 1$, so they are linearly independent over $\mathbb{Q}$. The field $k(\eta^*)$ is dense in $C = \mathbb{F}$. So $\eta^*$ is a system of $\mathbb{F}$, and its member $\eta_{j_0}^p$ lies in $E$.

(3) By Lemma 6.26.1, part 2, $\sigma(\mathbb{F}^p(s)) = \mathbb{F}_1^p(\sigma(s))$. By part 1 of that lemma for $\sigma$ and for $\sigma^{-1}$, $\sigma$ gives a bijection between the systems of $\mathbb{F}$ and of $\mathbb{F}_1$, and so between their members. The second claim follows from the first, by the text after Definition 6.26.15.

(4) Let $\mathbb{F}$ satisfy (NF), and let $s \in \mathbb{F} \setminus \mathbb{F}^p$. Let $y \in \mathbb{F}^p(s)$ be a member of a system. By Lemma 6.26.4 there is a system $(T', X')$ with $T' = y$, and $\mathbb{F}^p(s) = \mathbb{F}^p(T')$ by (P5). So the condition holds with $\varphi$ the identity. Conversely, let $\varphi$ and $(T', X')$ be as in the condition. By Lemma 6.26.1, part 2, with $\lambda = 1$, $\varphi^{-1}(\mathbb{F}^p(\varphi(s))) = \mathbb{F}^p(s)$, so $\varphi^{-1}(T') \in \mathbb{F}^p(s)$. By part 1 of that lemma, $\varphi^{-1}(T')$ is a member of the system $(\varphi^{-1}(T'), \varphi^{-1}(X'))$. $\square$

By the text after Lemma 6.12.15, the sufficient condition after Problem 6.11.13 says: for each $s \in \mathbb{F} \setminus \mathbb{F}^p$ there is a system $(T'', X'')$ with $ds \in \mathbb{F}\,dT''$. So (NF) is also this condition. Part 2 shows that (NF) for $s$ is a strong form of $s \in \mathcal{S}$: the field $\mathbb{F}(s^{1/p})$ has a system that keeps $m$ members of the smaller field $\mathbb{F}$. The text after Problem 6.11.13 explains why the method of Corollary 6.11.6 does not move a system of $\mathbb{F}(s^{1/p})$ into a system of this form. Whether such a system always exists when $s \in \mathcal{S}$ is open (Problem 6.26.27).

**Proposition 6.26.17 ((NF) gives (UP)).** If (NF) holds for $s \in \mathbb{F} \setminus \mathbb{F}^p$, then $s \in \mathcal{S}$. So if $\mathbb{F}$ satisfies (NF), then $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Proposition 6.11.11, parts 3 and 4, and (P5), with their status.

This statement is not in Lean.

*Proof.* Let $y \in \mathbb{F}^p(s)$ be a member of a system. By the text after Definition 6.26.15, $\mathbb{F}^p(s) = \mathbb{F}^p(y)$. By Proposition 6.11.11, part 4, for that system, $y \in \mathcal{S}$. By Proposition 6.11.11, part 3, $s \in \mathcal{S}$. $\square$

The converse is the open question in the text after Lemma 6.12.15: if $s \in \mathcal{S}$, does (NF) hold for $s$? Problem 6.26.27 asks it for a whole field. The next statements give (NF) for some elements.

**Lemma 6.26.18 (a regular system of parameters).** Let $R$ be a regular local ring of dimension $n$ with $k \subseteq R \subseteq \mathbb{F}$, whose residue field is $k$ through the map $k \to R/\mathfrak{m}_R$. Assume that $\nu \ge 0$ on $R$ and $\nu > 0$ on $\mathfrak{m}_R$, and that the field of fractions of $R$ is dense in $\mathbb{F}$. Let $z = (z_1, \dots, z_n)$ be a regular system of parameters of $R$. Then $z$ is algebraically independent over $k$, and $k(z)$ is dense in $\mathbb{F}$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Volume 1, Proposition 1.10.1, with its status.

This statement is not in Lean.

*Proof.* Let $P \in k[Z_1, \dots, Z_n]$ be nonzero, and let $P_d$ be its nonzero homogeneous part of least degree $d$. Then $P(z) - P_d(z) \in \mathfrak{m}_R^{d+1}$. The coefficients of $P_d$ are in $k^\times$ or $0$, and the nonzero ones are not in $\mathfrak{m}_R$. By Volume 1, Proposition 1.10.1, $P_d(z) \notin \mathfrak{m}_R^{d+1}$. So $P(z) \notin \mathfrak{m}_R^{d+1}$, and $P(z) \ne 0$. So $z$ is algebraically independent over $k$. Put $\mu = \min_i\nu(z_i) > 0$. The ideal $\mathfrak{m}_R^N$ is generated by the monomials of degree $N$ in $z$, so $\nu \ge N\mu$ on it. Let $f \in R$. We show by induction on $N$ that there is $P_N \in k[z]$ with $f - P_N \in \mathfrak{m}_R^N$. For $N = 1$ take the element of $k$ with the residue of $f$. If $f - P_N = \sum_{|\alpha| = N}z^\alpha r_\alpha$ with $r_\alpha \in R$, choose $c_\alpha \in k$ with $r_\alpha - c_\alpha \in \mathfrak{m}_R$, and put $P_{N+1} = P_N + \sum_\alpha c_\alpha z^\alpha$. Then $f - P_{N+1} \in \mathfrak{m}_R^{N+1}$. So $\nu(f - P_N) \ge N\mu$, and $R$ lies in the closure of $k[z]$. The closure of $k(z)$ is a field, so it contains the field of fractions of $R$, and so it is $\mathbb{F}$. $\square$

**Lemma 6.26.19 (monomials).** Let $\zeta = (\zeta_0, \dots, \zeta_m)$ be algebraically independent over $k$ with $k(\zeta)$ dense in $\mathbb{F}$, and assume that the values $\nu(\zeta_0), \dots, \nu(\zeta_m)$ span a $\mathbb{Q}$-vector space of dimension $m$. Let $v \in \mathbb{Z}^{m+1}$ with $v \notin p\mathbb{Z}^{m+1}$. Then there are a system $(T', X')$ of $\mathbb{F}$ with $k(T', X') = k(\zeta)$ and a member $Y_0$ of it with $\mathbb{F}^p(\zeta^v) = \mathbb{F}^p(Y_0)$. So $\zeta^v \notin \mathbb{F}^p$, and (NF) holds for $\zeta^v$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Definition 6.11.7, Lemma 6.11.9, part 1, and (P4), with their status.

This statement is not in Lean.

*Proof.* We follow the proof of Lemma 6.12.6. Write $v = nv_0$ with $n > 0$ the greatest common divisor of the entries of $v$. Then $p \nmid n$, and $v_0$ is primitive, so it is the first vector of a basis $v_0, v_1, \dots, v_m$ of $\mathbb{Z}^{m+1}$. Put $Y_j = \zeta^{v_j}$. The basis is invertible over $\mathbb{Z}$, so $k(Y) = k(\zeta)$. This field has the transcendence degree $m + 1$ over $k$ and is generated by the $m + 1$ elements $Y_j$, so they are algebraically independent over $k$. The values $\nu(Y_j)$ span the same $\mathbb{Q}$-vector space as the values $\nu(\zeta_j)$, of dimension $m$. So there is an index $j_0$ such that the $m$ values $\nu(Y_j)$ with $j \ne j_0$ are a basis of it. Put $T' = Y_{j_0}$, and let $X'$ be the other $Y_j$. The field $\mathbb{F}$ is complete, its valuation has rank one and is trivial on $k$, its residue field is $k$ and its value group has the rational rank $m$, because $\mathbb{F}$ is a rational complete field. The elements $T', X'$ are algebraically independent over $k$, the values $\nu(X')$ are linearly independent over $\mathbb{Q}$, and $k(T', X') = k(\zeta)$ is dense in $\mathbb{F}$. So $(T', X')$ is a system by Definition 6.11.7, and $Y_0$ is a member of it. By Lemma 6.11.9, part 1, $Y_0 \notin \mathbb{F}^p$. Now $\zeta^v = Y_0^n$, and $\mathbb{F}^p(\zeta^v) = \mathbb{F}^p(Y_0)$ by (P4). So $\zeta^v \notin \mathbb{F}^p$. $\square$

**Proposition 6.26.20 (a monomial times a unit).** Let $R$ be as in Lemma 6.26.18 with $n = m + 1$, and let $z = (z_0, \dots, z_m)$ be a regular system of parameters of $R$ whose values span a $\mathbb{Q}$-vector space of dimension $m$. Let $s \in \mathbb{F} \setminus \mathbb{F}^p$, and assume that $\mathbb{F}^p(s)$ contains an element $g = c^puz^v$ with $c \in \mathbb{F}^\times$, $u \in R^\times$ and $v \in \mathbb{Z}^{m+1} \setminus p\mathbb{Z}^{m+1}$. Then (NF) holds for $s$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemmas 6.26.18 and 6.26.19, (P4) and (P5), with their status.

This statement is not in Lean.

*Proof.* Choose $i$ with $p \nmid v_i$, and $a \in \{1, \dots, p - 1\}$ with $av_i \equiv 1$ modulo $p$. Write $av_i = 1 + pq$ with $q \in \mathbb{Z}$. Put $z'_i = z_iu^a$ and $z'_j = z_j$ for $j \ne i$. The element $u^a$ is a unit of $R$, so $z'$ generates $\mathfrak{m}_R$, and it is a regular system of parameters. Since $u$ and $u^{-1}$ lie in $R$, $\nu(u) = 0$, so $\nu(z'_j) = \nu(z_j)$ for each $j$. As in the proof of Proposition 6.12.7, $z'^{av} = z^{av}u^{a \cdot av_i} = z^{av}u^au^{apq}$, so $(g/c^p)^a = u^az^{av} = z'^{av}(u^{-aq})^p$. By Lemma 6.26.18, $z'$ is algebraically independent over $k$ and $k(z')$ is dense in $\mathbb{F}$. The vector $av$ is not in $p\mathbb{Z}^{m+1}$, because its entry $av_i$ is $1 + pq$. Lemma 6.26.19 for $\zeta = z'$ and the vector $av$ gives a member $Y_0$ of a system with $\mathbb{F}^p(z'^{av}) = \mathbb{F}^p(Y_0)$. Since $(g/c^p)^a$ is $z'^{av}$ times a nonzero $p$-th power, $\mathbb{F}^p((g/c^p)^a) = \mathbb{F}^p(z'^{av})$. By (P4), $\mathbb{F}^p((g/c^p)^a) = \mathbb{F}^p(g/c^p) = \mathbb{F}^p(g)$. So $\mathbb{F}^p(g) = \mathbb{F}^p(Y_0)$, and $g \notin \mathbb{F}^p$. Since $g \in \mathbb{F}^p(s)$, (P5) gives $\mathbb{F}^p(s) = \mathbb{F}^p(g)$, and $Y_0 \in \mathbb{F}^p(s)$. $\square$

The proof of Lemma 6.12.6 gives $\mathbb{F}^p(\zeta^v) = \mathbb{F}^p(Y_0)$ for a member $Y_0$ of a system. The proofs of Proposition 6.12.7 and Lemma 6.12.15, part 2, give $\mathbb{F}^p(s) = \mathbb{F}^p(\zeta'^{av})$ and $\mathbb{F}^p(s) = \mathbb{F}^p(\zeta^v)$, by (P4) and Lemma 6.12.15, part 1, and Lemma 6.12.6 then gives a member $Y_0$ of a system with $\mathbb{F}^p(s) = \mathbb{F}^p(Y_0)$. So (NF) holds for the elements of these three statements. We did not check whether the proof of Proposition 6.12.10 gives (NF) for the elements of $\hat K \setminus \mathbb{F}^p$, and we claim nothing about them.

**Proposition 6.26.21 ((NF) for rational rank one).** Assume (G). Let $m = 1$. Then $\mathbb{F}$ satisfies (NF).

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on the readings (G1) to (G4), Corollary 6.13.10, Proposition 6.11.11, part 2, Lemmas 6.26.1 and 6.26.19, and (P5), with their status.

This statement is not in Lean.

*Proof.* Let $(\xi, \eta)$ be a positive system of $\mathbb{F}$ (text before Lemma 6.12.3), and let $s \in \mathbb{F} \setminus \mathbb{F}^p$. The field $k(\xi, \eta)$ is dense, so there is $s' = P/Q$ with $P, Q \in k[\xi, \eta]$, $Q \ne 0$, and $\nu(s' - s) > C_s$. By Proposition 6.11.11, part 2, $s' = \varphi(s)$ for an automorphism $\varphi$ of the valued field $\mathbb{F}$ over $k$. So $s' \notin \mathbb{F}^p$. Put $s'' = Q^ps' = PQ^{p-1} \in k[\xi, \eta]$. Then $\mathbb{F}^p(s'') = \mathbb{F}^p(s')$, and $s'' \notin \mathbb{F}^p$. Since $k = k^p$, $k[\xi^p, \eta^p] \subseteq \mathbb{F}^p$, so $s'' \notin k[\xi^p, \eta^p]$. By (G), Corollary 6.13.10 applies to $s''$. In its case 1, $\mathbb{F}^p(s'') = \mathbb{F}^p(y)$, where $y$ is a member of the system $(y, x)$. In its case 2, $\mathbb{F}^p(s'') = \mathbb{F}^p(y_1^{n_1}y_2^{n_2})$ with a system $(y_1, y_2)$ and $n_1, n_2 \in \{1, \dots, p - 1\}$. The values of $y_1, y_2$ span $\Gamma \otimes \mathbb{Q}$, which has the dimension $1$, and $(n_1, n_2) \notin p\mathbb{Z}^2$. Lemma 6.26.19 gives a member $Y_0$ of a system with $\mathbb{F}^p(y_1^{n_1}y_2^{n_2}) = \mathbb{F}^p(Y_0)$. So in both cases $\mathbb{F}^p(s')$ contains a member $Y$ of a system $\zeta$. By Lemma 6.26.1, part 2, for $\varphi^{-1}$, $\varphi^{-1}(\mathbb{F}^p(s')) = \mathbb{F}^p(s)$, so $\varphi^{-1}(Y) \in \mathbb{F}^p(s)$. By part 1 of that lemma, $\varphi^{-1}(Y)$ is a member of the system $\varphi^{-1}(\zeta)$. $\square$

So for $m = 1$ the condition (NF) follows from (G). For $m = 2$, (U2) gives $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$, but (NF) is open (Problem 6.26.28).

### The direction property

**Definition 6.26.22 (the direction property).** We say that $\mathbb{F}$ has the *direction property* (DIR) if for each $g \in \mathbb{F} \setminus \mathbb{F}^p$ there is a member $y$ of a system of $\mathbb{F}$ with $g \parallel y$. We say that $\mathbb{F}$ satisfies (NF$\parallel$) if for each $s \in \mathbb{F} \setminus \mathbb{F}^p$ there is $s' \in \mathbb{F} \setminus \mathbb{F}^p$ with $s \parallel s'$ such that (NF) holds for $s'$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Definition 6.22.1 and Definition 6.26.15, with their status.

This statement is not in Lean.

By Lemma 6.26.4, in (DIR) the member $y$ can be the first member of a system. By Lemma 6.24.11, a field of rational rank one of the analytic regime has (DIR) under (G) and (B1).

**Proposition 6.26.23 (mixed ties with two terms over a base with (DIR)).** Let $\mathbb{F}_0$ be a rational complete field of rational rank $m_0 \ge 1$ of the analytic regime with (DIR), and let $\mathbb{F} = \mathbb{F}_0\langle z\rangle$ be as in Definition 6.16.2. Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a mixed tie with two terms, $A(s) = \{pb, a_1\}$ with $a_1 \notin p\mathbb{Z}^J$, and assume that $v = a_1 - pb$ is primitive. Then $s \in \mathcal{S}(\mathbb{F})$. In particular, for $J = \{1\}$ the elements of Problem 6.16.16 with $n = \pm 1$ lie in $\mathcal{S}(\mathbb{F})$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.26.4, Propositions 6.16.3, 6.16.4, 6.16.18 and 6.16.19, Lemmas 6.16.7 and 6.16.17, (D2), Corollary 6.15.5, Remark 6.12.5, part 2, and Proposition 6.11.11, parts 3 and 4, with their status.

This statement is not in Lean.

*Proof.* We write the proof of Theorem 6.24.12, part 1, for a base of rational rank $m_0$, with (DIR) in place of Lemma 6.24.11. Put $\delta = d(s)$, $A = A(s)$ and $s_A = \sum_{a \in A}g_az^a$. By Proposition 6.16.18, part 2, $s \in \mathcal{S}(\mathbb{F})$ if and only if $s_A \in \mathcal{S}(\mathbb{F})$, and $s_A \notin \mathbb{F}^p$, $d(s_A) = \delta$ and $A(s_A) = A$. By Proposition 6.16.3, parts 3 and 4, the coefficient of $s_A$ at $a \in A$ is $g_a$, and its other coefficients are $0$. Since $e_{pb}(s) = \delta$ is finite, $g_{pb} \notin \mathbb{F}_0^p$, and since $e_{a_1}(s)$ is finite, $g_{a_1} \ne 0$.

By (DIR) and Lemma 6.26.4 there are a system $(y, y')$ of $\mathbb{F}_0$, with $y' = (y'_1, \dots, y'_{m_0})$, and $c \in \mathbb{F}_0^\times$ with $d_0(g_{pb} - c^py) > d_0(g_{pb})$. Put $r_0 = g_{pb} - c^py$ and $r_1 = r_0z^{pb}$. Then $e_{pb}(r_1) = d_0(r_0) + pb \cdot w > d_0(g_{pb}) + pb \cdot w = \delta$, and $e_a(r_1) = \infty$ for $a \ne pb$. By Lemma 6.16.7, parts 3 and 4, $\operatorname{dist}(r_1, \mathbb{F}^p) > \delta$, and so $\operatorname{dist}(-r_1, \mathbb{F}^p) > \delta$ by (D2). By Lemma 6.16.17, part 4, $s_A - r_1 \notin \mathbb{F}^p$, $d(s_A - r_1) = \delta$ and $A(s_A - r_1) = A$, and by Corollary 6.15.5, $s_A - r_1 \in \mathcal{S}(\mathbb{F})$ if and only if $s_A \in \mathcal{S}(\mathbb{F})$. Now
$$s_A - r_1 = c^pyz^{pb} + g_{a_1}z^{a_1} = (cz^b)^p(y + qz^v), \qquad q = g_{a_1}/c^p \in \mathbb{F}_0^\times.$$
The element $s_A - r_1$ is not in $\mathbb{F}^p$, so $s_* = y + qz^v$ is not in $\mathbb{F}^p$, and by Proposition 6.11.11, part 3, $s_A - r_1 \in \mathcal{S}$ if and only if $s_* \in \mathcal{S}$.

Since $v$ is primitive, there is $\kappa \in \mathbb{Z}^J$ with $v \cdot \kappa = 1$. Put $Z_j = q^{\kappa_j}z_j$ and $w'_j = w_j + \kappa_j\nu(q)$. By Proposition 6.16.19, part 3, $w'$ is independent modulo $\Gamma_0 \otimes \mathbb{Q}$, and $\mathbb{F} = \mathbb{F}_0\langle Z\rangle$ with the weights $w'$. Also $Z^v = q^{v \cdot \kappa}z^v = qz^v$, so $s_* = y + Z^v$. By Proposition 6.16.4, part 1, for the data $\mathbb{F}_0$, $(y, y')$, $w'$ and $Z$, the family $(y, y', Z)$ is a system of $\mathbb{F}$ with $T = y$. Since $Z^v \in k(Z)$, $k(s_*, y', Z) = k(y, y', Z)$. The values of $y'$ and $Z$ are those of the system $(y, y', Z)$, so they are linearly independent over $\mathbb{Q}$. By Remark 6.12.5, part 2, $(s_*, y', Z)$ is a system of $\mathbb{F}$ with $T = s_*$, and $s_* \in \mathcal{S}$ by Proposition 6.11.11, part 4. So $s \in \mathcal{S}(\mathbb{F})$.

For $J = \{1\}$ the element $g + g'y^n$ of Problem 6.16.16 has the mixed tie $A = \{0, n\}$ (text after Problem 6.16.16), so $pb = 0$, $a_1 = n$ and $v = n$, which is primitive if $n = \pm 1$. $\square$

The proposition does not use (UP) for $\mathbb{F}_0$, and so it does not use Theorem 3.48.7.

**Proposition 6.26.24 (the fields of Theorem 6.22.18 have (DIR)).** Let $\mathbb{F}$ be a field of Theorem 6.22.18. Then $\mathbb{F}$ has (DIR).

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found after the repairs. It depends on Theorem 6.22.18, parts 1 and 3, the choice $w_1 < \dots < w_m$ of Section 6.22, and Remark 6.12.5, part 2, with their status.

This statement is not in Lean.

*Proof.* Let $g \in \mathbb{F} \setminus \mathbb{F}^p$. By Theorem 6.22.18, part 3, $g \parallel L$ with $L = \lambda_0T + \sum_i\lambda_ix_i^{-1}$ and $(\lambda_0, \dots, \lambda_m) \ne 0$ in $k^{m+1}$. We show that $L$ is a member of a system. By Theorem 6.22.18, part 1, $\zeta = (T, x_1^{-1}, \dots, x_m^{-1})$ is a system, with the values $\nu(x_i^{-1}) = -w_i$. If $\lambda_0 \ne 0$, then $k(L, x^{-1}) = k(\zeta)$, and $(L, x^{-1})$ is a system by Remark 6.12.5, part 2. Let $\lambda_0 = 0$, and let $i_0$ be the largest index with $\lambda_{i_0} \ne 0$. The values $-w_i$ are pairwise different, and $-w_{i_0}$ is the least of the values $-w_i$ with $\lambda_i \ne 0$, because the $w_i$ increase. So $\nu(L) = -w_{i_0}$. Replace $x_{i_0}^{-1}$ by $L$ in $\zeta$. The new family generates $k(\zeta)$ over $k$, because $\lambda_{i_0} \ne 0$, and the values of its last $m$ members are the values $-w_1, \dots, -w_m$, which are linearly independent over $\mathbb{Q}$. By Remark 6.12.5, part 2, it is a system, and $L$ is a member of it. $\square$

**Proposition 6.26.25 (the condition (NF$\parallel$)).** (NF) gives (NF$\parallel$), (DIR) gives (NF$\parallel$), and (NF$\parallel$) gives $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.22.2, parts 2 and 3, and Proposition 6.26.17, with their status.

This statement is not in Lean.

*Proof.* By Lemma 6.22.2, part 2, $s \parallel s$. So (NF) gives (NF$\parallel$) with $s' = s$. Under (DIR), $s \parallel y$ for a member $y$ of a system, and (NF) holds for $y$, because $y \in \mathbb{F}^p(y)$. So (DIR) gives (NF$\parallel$) with $s' = y$. Assume (NF$\parallel$), and let $s \in \mathbb{F} \setminus \mathbb{F}^p$ with $s \parallel s'$ as there. By Proposition 6.26.17, $s' \in \mathcal{S}$, and by Lemma 6.22.2, part 3, $s \in \mathcal{S}$. $\square$

So the fields of Theorem 6.22.18 satisfy (NF$\parallel$), and this gives a second form of the last step of the proof of Theorem 6.22.18, part 3. The known bases with (DIR) are the fields of rational rank one under (G) and (B1) (Lemma 6.24.11), the base field of Section 6.19 without (G) (Corollary 6.22.21, part 3, with its status, and the argument of Proposition 6.26.24), and the fields of Theorem 6.22.18 (Proposition 6.26.24). The base field of Section 6.19 has the rational rank one, and its distances lie in its value group (Corollary 6.19.21), so it gives no tie. For the fields of Theorem 6.22.18, Proposition 6.26.9 already gives $\mathcal{S}(\mathbb{F}_0\langle z\rangle) = \mathbb{F}_0\langle z\rangle \setminus \mathbb{F}_0\langle z\rangle^p$, and they have no ties. So for a base of rational rank at least $2$, Proposition 6.26.23 gives no new case of (UP) for a known field. Its use is for a base with (DIR) and a distance outside the rational span of its value group, and we know no such base of rational rank at least $2$ in the open class.

**Remark 6.26.26 (where the proof of Theorem 6.24.12 uses rational rank one).** The proof of Theorem 6.24.12, part 1, cites Lemma 6.24.11, Propositions 6.16.3, 6.16.4, 6.16.18 and 6.16.19, Lemmas 6.16.7 and 6.16.17, (D2), Corollary 6.15.5, Remark 6.12.5 and Proposition 6.11.11. Of these, only Lemma 6.24.11 is stated for a base of rational rank one. The text after Definition 6.16.2 says that Lemma 6.16.1, Propositions 6.16.3 and 6.16.4 and Lemma 6.16.7 hold for each choice of the data, and Propositions 6.16.18 and 6.16.19 and Lemma 6.16.17 are stated in the setting of Definition 6.16.2 with a base of rational rank $m_0$. Corollary 6.15.5, Remark 6.12.5 and Proposition 6.11.11 are stated for each $m$. So in part 1 the rank one enters only through Lemma 6.24.11, that is, through (DIR), and Proposition 6.26.23 is part 1 with (DIR) as a hypothesis. We compared the statements and their hypotheses, and we did not read their proofs again for a hidden use of the rank one. Part 2 of Theorem 6.24.12 uses Theorem 6.24.5 and Lemma 6.21.12 with $m = 1$, whose statements are for a base of rational rank one, and we do not extend it.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Theorem 6.24.12, Lemma 6.24.11 and the statements named in the remark, with their status.

This statement is not in Lean.

### Problems

**Problem 6.26.27 ((UP) and (NF)).** Let $m \ge 2$, and let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime with $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$. Decide whether $\mathbb{F}$ satisfies (NF).

Status: open.

This statement is not in Lean.

**Problem 6.26.28 ((NF) for rational rank 2).** Decide whether each rational complete field of rational rank $2$ of the analytic regime satisfies (NF). Under (U2) this is the case $m = 2$ of Problem 6.26.27.

Status: open.

This statement is not in Lean.

**Problem 6.26.29 ((NF) for the fields with equal distances).** Decide whether the fields of Theorem 6.22.18 satisfy (NF). They satisfy (NF$\parallel$) by Propositions 6.26.24 and 6.26.25.

Status: this section does not decide it. Corollary 6.27.2, part 4, gives a positive answer, with the status of Theorem 6.22.18.

This statement is not in Lean.

**Problem 6.26.30 (a base of rational rank 2 in the open class).** Decide whether there is a rational complete field $\mathbb{F}_2$ of rational rank $2$ of the analytic regime with $s_{\mathbb{F}_2} \le 1$ and $\operatorname{er}(\mathbb{F}_2) = 2$ that has an element $g \in \mathbb{F}_2 \setminus \mathbb{F}_2^p$ with $d_2(g) \notin \Gamma_2 \otimes \mathbb{Q}$. Without the condition $s_{\mathbb{F}_2} \le 1$ such a field exists (Example 6.26.11).

Status: answered. The answer is yes, by Theorem 6.31.10, with the status of that theorem.

This statement is not in Lean.

**Problem 6.26.31 (essential rank 3 in the open class).** Decide whether there is a rational complete field $\mathbb{F}$ of rational rank $3$ of the analytic regime in the open class with $\operatorname{er}(\mathbb{F}) = 3$ and $s_{\mathbb{F}} \ge 1$.

Status: open.

This statement is not in Lean.

### What this section does not prove

- It does not prove (UP) for any general field of rational rank $m \ge 3$. Theorem 7.14.1 solves Problem 6.11.13 by another route. The fields for which it gives (UP) are special fields.
- It does not prove local uniformization or resolution of singularities in characteristic $p$ in any new case, and in particular not in dimension $4$ or more.
- It does not decide whether (UP) gives (NF) for any $m \ge 2$, and it does not prove (NF) for $m = 2$ or for the fields of Theorem 6.22.18 (Problems 6.26.27 to 6.26.29). Section 6.27 answers Problem 6.26.29. The proof of (NF) for $m = 1$ depends on (G).
- It does not compute the essential rank of the fields of Section 6.23 with $m \ge 3$. It proves only $\operatorname{er}(\mathbb{F}) \ge 2$ for them.
- It does not describe the essential rank by the norm of Section 6.19 or by the distances, and it gives no method to compute it from one system.
- It does not decide Problems 6.26.30 and 6.26.31. For $m = 3$ and $\operatorname{er}(\mathbb{F}) = 2$ it does not decide the ties over a base with a distance outside the rational span of its value group, except the mixed ties of Proposition 6.26.23 under (DIR).
- It does not extend the pure ties of Theorem 6.24.12, part 2, or Propositions 6.24.13 to 6.24.15, to a base of rational rank at least $2$.
- It does not check whether the proof of Proposition 6.12.10 gives (NF) for the elements of that proposition.
- Corollary 6.26.12 uses Corollary 6.25.16 with its status, and so (G) and (U2).

### Status

- Every numbered statement of this section is new in this text, except the problems, which are open. The numbered statements had one line by line check inside the project by a reader of the project who did not write them, and no false step was found in the proofs of the numbered results. The repairs of that check are in the text: the hypothesis (U2) and the transport by Lemma 6.26.1 in Remark 6.26.13, parts 2 and 3, the citation of the proof of Corollary 6.16.12 in part 7 of that remark, the fields that Remark 6.26.14 names, the dependences in the status line of Proposition 6.26.24, the second item of this list, and six sentences of the text between the statements. The check read these cited statements as statements only and did not read their proofs again: the facts (F1), (F4), (P1) to (P5), (D1), (D2) and (E1), Propositions 6.16.3 and 6.16.6, Lemma 6.16.7, Theorem 6.15.3, Lemma 6.10.3, Theorem 6.22.18 and the results of Section 6.23. No outside expert has read the statements, and they are not in a journal.
- Corollary 6.26.12 uses (G) and (U2) through Corollary 6.25.16. Proposition 6.26.21 uses (G) through Corollary 6.13.10. Proposition 6.26.23 has (DIR) for the base as a hypothesis. Remark 6.26.13 uses (U2) in parts 2, 3 and 6, and (DIR) for the base in part 7. The text after Corollary 6.26.12 uses (G), (B1) and (U2) through Corollary 6.24.18 in one sentence, and it says so. The other statements use no named hypothesis, but Proposition 6.26.9 and the examples use (UP) for some bases, with the status of the statements that give it.
- Lemma 6.26.1, Proposition 6.26.2, Lemmas 6.26.3 and 6.26.4, Proposition 6.26.7, Propositions 6.26.16 and 6.26.17 and Lemmas 6.26.18 and 6.26.19 depend only on the facts of Sections 6.1, 6.11, 6.12 and 6.13 that they name, on Lemma 6.16.1, Definition 6.16.2, Proposition 6.16.4, Volume 1, Proposition 1.10.1, and the uniqueness of the completion [Kuh-book], with their status.
- Proposition 6.26.8, part 3, depends on Lemma 6.10.3. Proposition 6.26.9 depends on Theorem 6.16.10 and Remark 6.16.11. Example 6.26.11 depends on the results of Section 6.23 that it names and on Proposition 6.12.1, part 2, which depends on Theorem 5.1.1 with its status. Proposition 6.26.23 depends on the statements of Sections 6.11, 6.12, 6.15 and 6.16 that its status line names. Propositions 6.26.9 and 6.26.24 depend on Theorem 6.22.18.
- The proofs take these statements of other sections as given, with their status, and did not read their proofs again: Lemma 6.10.3, Corollary 6.10.17, Lemma 6.11.9, Proposition 6.11.11, Remark 6.11.14, Proposition 6.12.1, Remark 6.12.5, Lemma 6.12.6, Proposition 6.12.7, Lemma 6.12.15, Corollary 6.13.10, Corollary 6.15.5, Lemma 6.16.1, Propositions 6.16.3 and 6.16.4, Remark 6.16.5, Lemma 6.16.7, Theorem 6.16.10, Remark 6.16.11, Corollary 6.16.12, Example 6.16.13, Lemma 6.16.17, Propositions 6.16.18 and 6.16.19, Proposition 6.19.14, Lemma 6.22.2, Lemma 6.22.13, Proposition 6.22.16, Theorem 6.22.18, Corollary 6.23.10, Lemma 6.23.11, Proposition 6.23.13, Theorem 6.23.15, Remark 6.23.27, Lemma 6.24.11, Theorem 6.24.12, Corollary 6.24.18, Lemma 6.24.20, Corollary 6.24.21, Corollary 6.25.16 and Volume 1, Proposition 1.10.1.
- No statement of this section is in Lean, and the map has no nodes for them.

### Notes and references

The essential rank measures how far a rational complete field is from the fields with spectator coordinates of Section 6.16. A part of a system whose subfield has the least possible rational rank splits off as a base, and the other members become spectator coordinates with the Gauss valuation (Proposition 6.26.2). So the essential rank is the least rational rank of a base, and the value group bounds it from below by the number $m - s_{\mathbb{F}}$. The normal form condition asks that the field $\mathbb{F}^p(s)$ contains a coordinate. For $m = 1$ the normal form of Giraud, through Corollary 6.13.10, gives this coordinate, and the monomial case uses the change of one parameter by a unit, as in Section 6.12. The direction property is the form of the normal form condition that the proof of Theorem 6.24.12 needs. We do not claim that these statements are new in the literature.

- [Gir83] J. Giraud, Forme normale d'une fonction sur une surface de caractéristique positive, Bull. Soc. Math. France 111 (1983), 109 to 124. Used: the normal form on surfaces, through Corollary 6.13.10 and its quoted Theorem 6.13.4 and Proposition 6.13.5, in Proposition 6.26.21 and Corollary 6.26.12.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions and their uniqueness, the uniqueness of the extension of a complete valuation of rank one to a finite extension, and the fact that a dense subfield has the same value group and residue field, through (F1) and (F4), in Propositions 6.26.2 and 6.26.7.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: the associated graded ring of a regular local ring is a polynomial ring, through Volume 1, Proposition 1.10.1, in Lemma 6.26.18.
